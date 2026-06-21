#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayRcvSettleOrderDTO(AlipayModel):
    amount: Optional[MultiCurrencyMoneyOpenApi] = None
    ant_pd_code: Optional[str] = None
    apply_id: Optional[str] = None
    arrangement_no: Optional[str] = None
    biz_pd_code: Optional[str] = None
    fund_settle_time: Optional[str] = None
    initiative_settle: Optional[str] = None
    inst_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    ip_role_id_source: Optional[str] = None
    memo: Optional[str] = None
    order_no: Optional[str] = None
    pay_date: Optional[str] = None
    payee_account_branch_name: Optional[str] = None
    payee_account_name: Optional[str] = None
    payee_account_no: Optional[str] = None
    payee_account_type: Optional[str] = None
    payee_account_type_name: Optional[str] = None
    payee_ip_role_id: Optional[str] = None
    payer_account_branch_name: Optional[str] = None
    payer_account_name: Optional[str] = None
    payer_account_no: Optional[str] = None
    payer_account_type: Optional[str] = None
    payer_account_type_name: Optional[str] = None
    payer_ip_role_id: Optional[str] = None
    sales_product_code: Optional[str] = None
    settle_biz_type: Optional[str] = None
    settled_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    status: Optional[str] = None
    status_name: Optional[str] = None
