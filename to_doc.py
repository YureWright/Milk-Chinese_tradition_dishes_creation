import config
import random
import requests
import os
import re
import json
import logging
from datetime import datetime
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.table import _Cell
from docx.enum.table import WD_TABLE_ALIGNMENT
from log import setup_logger

def sanitize_filename(filename):
    """清理文件名中的非法字符"""
    illegal_chars = r'[\/:*?"<>|]'
    sanitized = re.sub(illegal_chars, '_', filename)
    sanitized = sanitized.strip('_ ').strip()
    if not sanitized:
        raise ValueError("清理后文件名为空")
    return sanitized

def set_paragraph_font(paragraph, font_name, font_size, bold=False, 
                      align=WD_ALIGN_PARAGRAPH.LEFT, first_line_indent=False):
    """设置段落字体格式，支持首行缩进"""
    paragraph.alignment = align
    
    # 首行缩进（两个中文字符宽度）
    if first_line_indent:
        indent = Pt(font_size * 2)
        paragraph.paragraph_format.first_line_indent = indent
        paragraph.paragraph_format.left_indent = None
        paragraph.paragraph_format.right_indent = None
    
    for run in paragraph.runs:
        run.font.name = font_name
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    return paragraph


def save_docx_with_suffix(doc, file_path):
    """
    保存docx文档，若文件已存在则添加数字后缀区分
    
    参数:
        doc: Document对象，已编辑好的文档
        file_path: 字符串，希望保存的文件路径
    """
    # 检查文件是否已存在
    if os.path.exists(file_path):
        # 分离文件名和扩展名
        file_dir, file_name = os.path.split(file_path)
        base_name, ext = os.path.splitext(file_name)
        
        # 确保扩展名是.docx
        if ext.lower() != '.docx':
            ext = '.docx'
        
        # 查找可用的文件名（添加数字后缀）
        counter = 1
        while True:
            # 构建新文件名，如"文档_1.docx"
            new_file_name = f"{base_name}_{counter}{ext}"
            new_file_path = os.path.join(file_dir, new_file_name)
            
            # 检查新文件名是否可用
            if not os.path.exists(new_file_path):
                file_path = new_file_path
                break
            
            counter += 1
    
    # 保存文档
    doc.save(file_path)
    return file_path

def set_cell_font(cell, font_name, font_size, align=WD_ALIGN_PARAGRAPH.LEFT):
    """设置表格单元格字体格式"""
    for paragraph in cell.paragraphs:
        set_paragraph_font(paragraph, font_name, font_size, align=align)
    return cell

def to_doc(json_dachu,json_yyshi,json_whjia,json_dpjia,logger):
    try:
        # 1. 准备保存目录
        save_dir = config.output_file
        os.makedirs(save_dir, exist_ok=True)
        logger.debug(f"保存目录已确认：{save_dir}")
            

        # 2. 准备文件名
        try:
            filename = sanitize_filename(json_dachu['菜名']) + '.docx'
        except ValueError as e:
            logger.error(f"文件名处理失败（标题：{json_dachu['菜名']}）：{str(e)}")
            raise
        file_path = os.path.join(save_dir, filename)
        logger.info(f"开始处理文件：{file_path}")

        #3.初始化word
        doc = Document()
            
        # 设置全局默认样式（正文）
        normal_style = doc.styles['Normal']
        normal_style.font.name = '仿宋'
        normal_style.font.size = Pt(12)  # 仿宋小四号
        normal_style._element.rPr.rFonts.set(qn('w:eastAsia'), '仿宋')
        
        # 4.设置标题
        title_para = doc.add_paragraph(f"{json_dachu['菜名']}创新菜品报告")
        set_paragraph_font(
            title_para,
            font_name='楷体',
            font_size=24,  # 小二号
            bold=True,
            align=WD_ALIGN_PARAGRAPH.CENTER
        )

        #5.填充正文
        def get_subpart(json_need):
            # 遍历字典中的键值对
            for key, value in json_need.items():  
                # 1. 处理标题（key）
                # 创建标题段落对象
                title_para = doc.add_paragraph()
                # 向段落中添加标题文本
                title_run = title_para.add_run(key)
                # 设置标题格式（传递段落对象）
                set_paragraph_font(
                    title_para,  # 传递段落对象而非字符串
                    font_name='宋体',
                    font_size=14,  # 小二号
                    bold=True,
                    align=WD_ALIGN_PARAGRAPH.LEFT
                )
                
                # 2. 处理内容（value）
                content = str(value)
                # 按换行拆分内容为多个段落
                paragraphs = re.split(r'\n\s*', content)
                for para_text in paragraphs:
                    if para_text.strip():  # 跳过空内容
                        # 创建内容段落对象
                        content_para = doc.add_paragraph(para_text.strip())
                        # 设置内容段落格式
                        set_paragraph_font(
                            content_para,  # 传递段落对象
                            '仿宋', 
                            12,
                            align=WD_ALIGN_PARAGRAPH.JUSTIFY,  # 两端对齐
                            first_line_indent=True  # 首行缩进
                        )

        title_json_dachu = doc.add_paragraph(f"一、{json_dachu['菜名']}烹饪技巧")
        set_paragraph_font(
            title_json_dachu,
            font_name='宋体',
            font_size=19,  # 小二号
            bold=True,
            align=WD_ALIGN_PARAGRAPH.LEFT
        )
        json_dachu_1=json_dachu.copy()
        del json_dachu_1['菜名']
        get_subpart(json_dachu_1)
        # 添加段落间距
        doc.add_paragraph()


        title_yyshi = doc.add_paragraph(f"二、{json_dachu['菜名']}营养评价")
        set_paragraph_font(
            title_yyshi,
            font_name='宋体',
            font_size=16,  # 小二号
            bold=True,
            align=WD_ALIGN_PARAGRAPH.LEFT
        )
        get_subpart(json_yyshi)
        # 添加段落间距
        doc.add_paragraph()

        title_whjia = doc.add_paragraph(f"三、{json_dachu['菜名']}文化解读")
        set_paragraph_font(
            title_whjia,
            font_name='宋体',
            font_size=16,  # 小二号
            bold=True,
            align=WD_ALIGN_PARAGRAPH.LEFT
        )
        get_subpart(json_whjia)
        # 添加段落间距
        doc.add_paragraph()

        title_dpjia = doc.add_paragraph(f"四、{json_dachu['菜名']}综合点评")
        set_paragraph_font(
            title_dpjia,
            font_name='宋体',
            font_size=16,  # 小二号
            bold=True,
            align=WD_ALIGN_PARAGRAPH.LEFT
        )
        json_dpjia_1=json_dpjia
        del json_dpjia_1['总分']
        get_subpart(json_dpjia)
        # 添加段落间距
        doc.add_paragraph()

            
        # 5. 保存文件并校验
        actual_path = save_docx_with_suffix(doc, file_path)
        file_path=actual_path
        if not os.path.exists(file_path) or os.path.getsize(file_path) == 0:
            logger.error(f"保存数据时出错：{str(e)}", exc_info=True)
            raise IOError(f"文件保存失败，生成的文件为空或不存在")
        
        logger.info(f"文件生成成功：{file_path}")
        return True
    
    except Exception as e:
        logger.error(f"处理数据时出错：{str(e)}", exc_info=True)
        return False
