#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiPcreditmerchantProductorderCancelModel(AlipayModel):
    biz_from: Optional[str] = None
    cancel_system_code: Optional[str] = None
    cancel_type: Optional[str] = None
    extending_info: Optional[str] = None
    from_app: Optional[str] = None
    memo: Optional[str] = None
    order_id: Optional[str] = None
    pid: Optional[str] = None
