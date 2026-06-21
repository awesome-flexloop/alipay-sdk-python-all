#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandDetail(AlipayModel):
    block_type: Optional[str] = None
    box_version: Optional[str] = None
    desc: Optional[str] = None
    img: Optional[str] = None
    index: Optional[str] = None
    key: Optional[str] = None
    material_id: Optional[str] = None
    name: Optional[str] = None
    public_bind_app_id: Optional[str] = None
    service_code: Optional[str] = None
