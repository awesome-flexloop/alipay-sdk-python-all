#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ReceivableConfirmOrder import ReceivableConfirmOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncSettleReceivableConfirmModel(AlipayModel):
    receivable_confirm_order_list: Optional[List[ReceivableConfirmOrder]] = None
