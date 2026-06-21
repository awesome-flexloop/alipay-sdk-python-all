#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoDocTemplateCreateModel(AlipayModel):
    content_md_5: Optional[str] = None
    content_type: Optional[str] = None
    convert_to_pdf: Optional[str] = None
    file_name: Optional[str] = None
