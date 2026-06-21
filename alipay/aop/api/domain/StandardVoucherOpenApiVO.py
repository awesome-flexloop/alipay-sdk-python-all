#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AccountInfoVO import AccountInfoVO
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StandardVoucherOpenApiVO(AlipayModel):
    algorithm_tag: Optional[str] = None
    balance: Optional[MultiCurrencyMoneyOpenApi] = None
    charge_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    coa_properties: Optional[str] = None
    dt: Optional[str] = None
    dw_log_type: Optional[str] = None
    event_code: Optional[str] = None
    ext_info: Optional[str] = None
    fund_biz_code: Optional[str] = None
    fund_biz_name: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    handle_status: Optional[str] = None
    hour: Optional[str] = None
    id: Optional[str] = None
    idempotent_id: Optional[str] = None
    inst_serial_no: Optional[str] = None
    manual_dist_demo: Optional[str] = None
    manual_dist_type: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    org_trans_no: Optional[str] = None
    ori_trans_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    ori_trans_rate: Optional[str] = None
    other_account: Optional[AccountInfoVO] = None
    out_biz_no: Optional[str] = None
    prod_code: Optional[str] = None
    rel_voucher_id: Optional[str] = None
    status: Optional[str] = None
    target_account: Optional[AccountInfoVO] = None
    tnt_inst_id: Optional[str] = None
    trans_account: Optional[AccountInfoVO] = None
    trans_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    trans_direction: Optional[str] = None
    trans_dt: Optional[str] = None
    trans_inst_id: Optional[str] = None
    tx_id: Optional[str] = None
    voucher_type: Optional[str] = None
    writeoff_voucher_id: Optional[str] = None
