#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DetectServiceEntity(AlipayModel):
    biz_uniq_id: Optional[str] = None
    content: Optional[str] = None
    detect_type_list: Optional[str] = None
    extend_info: Optional[str] = None
    pic_url_list: Optional[str] = None
    service: Optional[str] = None
    title: Optional[str] = None
