#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BoxDetail(AlipayModel):
    biz_id: Optional[str] = None
    block_type: Optional[str] = None
    box_version: Optional[str] = None
    desc: Optional[str] = None
    img: Optional[str] = None
    index: Optional[str] = None
    material_id: Optional[str] = None
    name: Optional[str] = None
    service_code: Optional[str] = None
    sub_service_code: Optional[str] = None
    url: Optional[str] = None
