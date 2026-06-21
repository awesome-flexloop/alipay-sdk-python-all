#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCityserviceExtOrdercompleteQueryModel(AlipayModel):
    order_type: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    sync_app_id: Optional[str] = None
