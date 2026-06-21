#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MutipleCurrencyDetail import MutipleCurrencyDetail
from alipay.aop.api.domain.Participant import Participant
from alipay.aop.api.domain.SignData import SignData
from alipay.aop.api.domain.TransferSceneReportInfo import TransferSceneReportInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransUniTransferModel(AlipayModel):
    biz_scene: Optional[str] = None
    business_params: Optional[str] = None
    mutiple_currency_detail: Optional[MutipleCurrencyDetail] = None
    order_title: Optional[str] = None
    original_order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    passback_params: Optional[str] = None
    payee_info: Optional[Participant] = None
    payer_info: Optional[Participant] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
    sign_data: Optional[SignData] = None
    trans_amount: Optional[str] = None
    transfer_scene_name: Optional[str] = None
    transfer_scene_report_infos: Optional[List[TransferSceneReportInfo]] = None
