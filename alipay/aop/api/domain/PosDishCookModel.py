#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosDishCookModel(AlipayModel):
    cook_channel: Optional[str] = None
    cook_id: Optional[str] = None
    cook_name: Optional[str] = None
    create_user: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    merchant_id: Optional[str] = None
    remarks: Optional[str] = None
    shop_id: Optional[str] = None
    source_from: Optional[str] = None
    status: Optional[str] = None
