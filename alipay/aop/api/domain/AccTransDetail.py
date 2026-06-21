#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AccPayeeInfo import AccPayeeInfo
from alipay.aop.api.domain.CertInfo import CertInfo
from alipay.aop.api.domain.OriTxnInfo import OriTxnInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccTransDetail(AlipayModel):
    alipay_order_no: Optional[str] = None
    cert_info: Optional[CertInfo] = None
    detail_no: Optional[str] = None
    ori_txn_info: Optional[OriTxnInfo] = None
    payee_info: Optional[AccPayeeInfo] = None
    reach_time: Optional[str] = None
    remark: Optional[str] = None
    settlement_currency: Optional[str] = None
    trans_amount: Optional[str] = None
    trans_currency: Optional[str] = None
