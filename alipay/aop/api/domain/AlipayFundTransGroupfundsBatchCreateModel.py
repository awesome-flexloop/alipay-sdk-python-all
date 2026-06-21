#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupFundsImcomeDetails import GroupFundsImcomeDetails
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransGroupfundsBatchCreateModel(AlipayModel):
    current_user_id: Optional[str] = None
    ext_param: Optional[str] = None
    income_details: Optional[List[GroupFundsImcomeDetails]] = None
    out_biz_no: Optional[str] = None
    source: Optional[str] = None
    total_amount: Optional[str] = None
