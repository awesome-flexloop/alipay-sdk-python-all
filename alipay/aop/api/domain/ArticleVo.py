#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArticleVo(AlipayModel):
    article_content: Optional[str] = None
    article_id: Optional[str] = None
    article_title: Optional[str] = None
    article_type: Optional[str] = None
    avatar: Optional[str] = None
    doctor_id: Optional[str] = None
    doctor_name: Optional[str] = None
    duration: Optional[str] = None
    hospital_name: Optional[str] = None
    third_class: Optional[str] = None
    title: Optional[str] = None
