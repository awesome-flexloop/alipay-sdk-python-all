#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiPcreditmerchantProductorderTransferModel(AlipayModel):
    active_datetime: Optional[str] = None
    extending_info: Optional[str] = None
    from_app: Optional[str] = None
    inactive_datetime: Optional[str] = None
    inactiving_datetime: Optional[str] = None
    ordered_channel: Optional[str] = None
    ordered_system_code: Optional[str] = None
    ordering_datetime: Optional[str] = None
    out_merchant_id: Optional[str] = None
    pid: Optional[str] = None
    ps_code: Optional[str] = None
    renew: Optional[str] = None
    taobao_order_id: Optional[str] = None
