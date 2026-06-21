#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CardRechargeDetail import CardRechargeDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneFlowcardRechargeNotifyModel(AlipayModel):
    biz_no: Optional[str] = None
    iccid: Optional[str] = None
    recharge_detail: Optional[CardRechargeDetail] = None
