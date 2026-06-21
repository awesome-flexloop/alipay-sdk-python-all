#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CloseExtendParams import CloseExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeCloseModel(AlipayModel):
    extend_params: Optional[CloseExtendParams] = None
    operator_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    trade_no: Optional[str] = None
