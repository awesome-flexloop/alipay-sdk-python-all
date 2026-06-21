#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AmpeDeviceModelInfo import AmpeDeviceModelInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AmpeProductInfo(AlipayModel):
    category_desc: Optional[str] = None
    category_id: Optional[str] = None
    device_model_list: Optional[List[AmpeDeviceModelInfo]] = None
    device_type: Optional[str] = None
    device_type_desc: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    invoke_app_id: Optional[str] = None
    product_id: Optional[str] = None
    product_name: Optional[str] = None
    product_pic: Optional[str] = None
    reject_memo: Optional[str] = None
    ship_quantity: Optional[str] = None
    status: Optional[str] = None
    status_desc: Optional[str] = None
