#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PointCard import PointCard
from alipay.aop.api.domain.SendRule import SendRule
from alipay.aop.api.domain.Voucher import Voucher
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoTool(AlipayModel):
    point_card: Optional[PointCard] = None
    send_rule: Optional[SendRule] = None
    status: Optional[str] = None
    voucher: Optional[Voucher] = None
    voucher_no: Optional[str] = None
