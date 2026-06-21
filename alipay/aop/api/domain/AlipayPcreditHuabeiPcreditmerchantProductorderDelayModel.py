#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiPcreditmerchantProductorderDelayModel(AlipayModel):
    extending_info: Optional[str] = None
    from_app: Optional[str] = None
    order_id: Optional[str] = None
    pid: Optional[str] = None
    renew_system_code: Optional[str] = None
    renewing_datetime: Optional[str] = None
