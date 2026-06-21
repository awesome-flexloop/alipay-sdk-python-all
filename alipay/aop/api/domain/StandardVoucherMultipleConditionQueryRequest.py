#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoney import MultiCurrencyMoney
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StandardVoucherMultipleConditionQueryRequest(AlipayModel):
    account_alias_name: Optional[str] = None
    account_no_list: Optional[str] = None
    algorithm_tag: Optional[str] = None
    black_trans_account_no_list: Optional[str] = None
    black_trans_inst_id_list: Optional[str] = None
    cur_page: Optional[str] = None
    env: Optional[str] = None
    fund_biz_code_list: Optional[str] = None
    handle_status_list: Optional[str] = None
    inst_serial_no: Optional[str] = None
    manual_dist_memo: Optional[str] = None
    manual_dist_type_list: Optional[str] = None
    memo: Optional[str] = None
    org_trans_no: Optional[str] = None
    other_account_alias_name: Optional[str] = None
    other_account_name: Optional[str] = None
    other_account_no: Optional[str] = None
    page_size: Optional[str] = None
    query_source: Optional[str] = None
    sort_type: Optional[str] = None
    status_list: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    trans_amount: Optional[MultiCurrencyMoney] = None
    trans_currency: Optional[str] = None
    trans_direction_list: Optional[str] = None
    trans_end: Optional[str] = None
    trans_inst_id_list: Optional[str] = None
    trans_start: Optional[str] = None
    voucher_type: Optional[str] = None
