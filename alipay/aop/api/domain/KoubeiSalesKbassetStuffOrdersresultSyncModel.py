#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AccessOrdersFeedBack import AccessOrdersFeedBack
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiSalesKbassetStuffOrdersresultSyncModel(AlipayModel):
    orders_feedback: Optional[List[AccessOrdersFeedBack]] = None
