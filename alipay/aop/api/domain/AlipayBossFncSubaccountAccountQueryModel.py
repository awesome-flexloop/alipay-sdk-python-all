#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubAccountInfoQueryOrder import SubAccountInfoQueryOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncSubaccountAccountQueryModel(AlipayModel):
    sub_account_info_query_order: Optional[SubAccountInfoQueryOrder] = None
