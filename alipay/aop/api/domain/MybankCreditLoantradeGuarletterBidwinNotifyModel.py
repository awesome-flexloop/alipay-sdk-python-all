#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BidDetailVO import BidDetailVO
from alipay.aop.api.domain.EnterpriseCustomerInfoVO import EnterpriseCustomerInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeGuarletterBidwinNotifyModel(AlipayModel):
    bid_detail: Optional[BidDetailVO] = None
    scheme_ar_no: Optional[str] = None
    winer_user_info: Optional[EnterpriseCustomerInfoVO] = None
