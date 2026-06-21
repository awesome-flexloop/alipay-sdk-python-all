#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAlideviceinfoOfflinecodeCreateModel(AlipayModel):
    biz_tag: Optional[str] = None
    biz_tid: Optional[str] = None
    biz_type: Optional[str] = None
    item_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    product_code: Optional[str] = None
    protocol_version: Optional[str] = None
    sn: Optional[str] = None
    supplier_id: Optional[str] = None
