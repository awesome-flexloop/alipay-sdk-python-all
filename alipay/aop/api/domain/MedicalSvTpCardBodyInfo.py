#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalSvTpCardBodyInfo(AlipayModel):
    content: Optional[str] = None
    image_url: Optional[str] = None
    link_url: Optional[str] = None
    remark: Optional[str] = None
    sub_contenet: Optional[str] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
