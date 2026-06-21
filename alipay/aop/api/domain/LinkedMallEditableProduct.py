#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LinkedMallEditableProduct(AlipayModel):
    desc_path: Optional[str] = None
    images: Optional[str] = None
    pic_url: Optional[str] = None
    product_status: Optional[str] = None
    title: Optional[str] = None
