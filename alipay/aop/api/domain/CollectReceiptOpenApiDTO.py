#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CollectReceiptOpenApiDTO(AlipayModel):
    bsn_no: Optional[str] = None
    bsn_ref_no: Optional[str] = None
    business_scene: Optional[str] = None
    channel: Optional[str] = None
    channel_log_no: Optional[str] = None
    channel_memo: Optional[str] = None
    collect_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    collect_date: Optional[str] = None
    collect_status: Optional[str] = None
    collected_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    creator: Optional[str] = None
    freeze_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    fund_log_id: Optional[str] = None
    gl_exchange_rate: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    payee_account_name: Optional[str] = None
    payee_account_no: Optional[str] = None
    payee_inst_id: Optional[str] = None
    payee_ip_role_id: Optional[str] = None
    payer_account_name: Optional[str] = None
    payer_account_no: Optional[str] = None
    payer_bank_branch_name: Optional[str] = None
    payer_inst_id: Optional[str] = None
    payer_ip_role_id: Optional[str] = None
    receipt_no: Optional[str] = None
    ref_trans_no: Optional[str] = None
    ref_trans_no_type: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    used_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    writeoff_relative_id: Optional[str] = None
