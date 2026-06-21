#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbCodeInfoVO(AlipayModel):
    batch_id: Optional[str] = None
    code_url: Optional[str] = None
    create_time: Optional[str] = None
    qr_code: Optional[str] = None
    resource_url: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    stuff_template: Optional[str] = None
    stuff_template_desc: Optional[str] = None
    stuff_type_desc: Optional[str] = None
    table_no: Optional[str] = None
