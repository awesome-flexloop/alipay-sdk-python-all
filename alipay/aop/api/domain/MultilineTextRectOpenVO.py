#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SignatoryStyle import SignatoryStyle
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MultilineTextRectOpenVO(AlipayModel):
    offset_x: Optional[str] = None
    offset_y: Optional[str] = None
    page: Optional[str] = None
    rect_id: Optional[str] = None
    rect_name: Optional[str] = None
    rect_style: Optional[SignatoryStyle] = None
    rect_value: Optional[str] = None
    required: Optional[str] = None
    seal_id: Optional[str] = None
    word_limit: Optional[str] = None
