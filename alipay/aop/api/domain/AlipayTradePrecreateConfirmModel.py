#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TradePrecreateConfirmExtendParam import TradePrecreateConfirmExtendParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradePrecreateConfirmModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_id_type: Optional[str] = None
    confirm_id: Optional[str] = None
    confirm_type: Optional[str] = None
    extend_params: Optional[TradePrecreateConfirmExtendParam] = None
    issuer_id: Optional[str] = None
