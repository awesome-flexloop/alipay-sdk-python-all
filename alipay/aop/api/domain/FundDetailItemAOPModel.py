#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SingleFundDetailItemAOPModel import SingleFundDetailItemAOPModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundDetailItemAOPModel(AlipayModel):
    single_fund_detail_item_aopmodel_list: Optional[List[SingleFundDetailItemAOPModel]] = None
