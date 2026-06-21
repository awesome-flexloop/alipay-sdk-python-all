#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OmsItemDeleteReq(AlipayModel):
    account_name: Optional[str] = None
    create_time: Optional[str] = None
    delete_time: Optional[str] = None
    item_code: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    platform: Optional[str] = None
    tag_code: Optional[str] = None
    tag_name: Optional[str] = None
