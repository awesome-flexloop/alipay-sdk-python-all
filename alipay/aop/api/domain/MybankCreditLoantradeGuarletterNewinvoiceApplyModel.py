#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditPayMoneyVO import CreditPayMoneyVO
from alipay.aop.api.domain.EnterpriseCustomerInfoVO import EnterpriseCustomerInfoVO
from alipay.aop.api.domain.ReceiveInfoVO import ReceiveInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeGuarletterNewinvoiceApplyModel(AlipayModel):
    apply_user_info: Optional[EnterpriseCustomerInfoVO] = None
    guar_order_no: Optional[str] = None
    invoice_amt: Optional[CreditPayMoneyVO] = None
    invoice_type: Optional[str] = None
    receive_info: Optional[ReceiveInfoVO] = None
    request_id: Optional[str] = None
