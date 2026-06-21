#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AccPayeeInfo import AccPayeeInfo
from alipay.aop.api.domain.CertInfo import CertInfo
from alipay.aop.api.domain.ExchangeRate import ExchangeRate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccDetailModel(AlipayModel):
    alipay_order_no: Optional[str] = None
    cert_info: Optional[CertInfo] = None
    detail_id: Optional[str] = None
    detail_no: Optional[str] = None
    error_code: Optional[str] = None
    error_msg: Optional[str] = None
    exchange_rate: Optional[ExchangeRate] = None
    gmt_create: Optional[str] = None
    gmt_finish: Optional[str] = None
    need_retry: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_info: Optional[AccPayeeInfo] = None
    payment_amount: Optional[str] = None
    payment_currency: Optional[str] = None
    remark: Optional[str] = None
    settlement_amount: Optional[str] = None
    settlement_currency: Optional[str] = None
    status: Optional[str] = None
    sub_status: Optional[str] = None
    trans_amount: Optional[str] = None
    trans_currency: Optional[str] = None
