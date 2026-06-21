#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GfacConsolidationEntryLineDTO import GfacConsolidationEntryLineDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfaccenterConsolidationAcceptModel(AlipayModel):
    acc_month: Optional[str] = None
    adjust_period: Optional[str] = None
    biz_chain: Optional[str] = None
    biz_date_time: Optional[str] = None
    biz_event_code: Optional[str] = None
    biz_module: Optional[str] = None
    biz_product_code: Optional[str] = None
    coa_type: Optional[str] = None
    exchange_date: Optional[str] = None
    exchange_rate: Optional[str] = None
    exchange_type: Optional[str] = None
    expect_account_date: Optional[str] = None
    je_desc: Optional[str] = None
    je_lines: Optional[List[GfacConsolidationEntryLineDTO]] = None
    je_name: Optional[str] = None
    je_no: Optional[str] = None
    memo: Optional[str] = None
    orig_currency_code: Optional[str] = None
    recon_inst: Optional[str] = None
    sob_currency_code: Optional[str] = None
    sob_type: Optional[str] = None
    src_app: Optional[str] = None
    submitter: Optional[str] = None
    use_user_rate_info: Optional[str] = None
