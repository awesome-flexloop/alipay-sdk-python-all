#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InteligentSendRule import InteligentSendRule
from alipay.aop.api.domain.InteligentVoucher import InteligentVoucher
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteligentPromoTool(AlipayModel):
    inteligent_send_rule: Optional[InteligentSendRule] = None
    inteligent_voucher: Optional[InteligentVoucher] = None
    status: Optional[str] = None
    voucher_no: Optional[str] = None
