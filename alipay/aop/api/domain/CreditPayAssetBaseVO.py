#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditPayMoneyVO import CreditPayMoneyVO
from alipay.aop.api.domain.CreditPayRefuseVO import CreditPayRefuseVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayAssetBaseVO(AlipayModel):
    available_amt: Optional[CreditPayMoneyVO] = None
    credit_enough: Optional[str] = None
    enable: Optional[str] = None
    has_current_account: Optional[str] = None
    name: Optional[str] = None
    pre_repay_desc: Optional[str] = None
    refuse_info: Optional[CreditPayRefuseVO] = None
    repay_day_desc: Optional[str] = None
    scheme_date: Optional[str] = None
    scheme_id: Optional[str] = None
    total_amt: Optional[CreditPayMoneyVO] = None
    type: Optional[str] = None
