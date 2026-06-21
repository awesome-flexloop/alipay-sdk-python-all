#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiPcreditmerchantProductorderSignModel(AlipayModel):
    category: Optional[str] = None
    due_type: Optional[str] = None
    from_app: Optional[str] = None
    inactive_datetime: Optional[str] = None
    industry: Optional[str] = None
    ordered_channel: Optional[str] = None
    ordered_system_code: Optional[str] = None
    out_merchant_id: Optional[str] = None
    pid: Optional[str] = None
    ps_code: Optional[str] = None
    shop_name: Optional[str] = None
    shop_type: Optional[str] = None
    sign_scene: Optional[str] = None
