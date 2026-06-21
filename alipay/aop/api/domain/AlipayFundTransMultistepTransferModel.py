#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MultiStepTransOrderDetailRequest import MultiStepTransOrderDetailRequest
from alipay.aop.api.domain.TransferSceneReportInfo import TransferSceneReportInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransMultistepTransferModel(AlipayModel):
    biz_scene: Optional[str] = None
    business_params: Optional[str] = None
    order_details: Optional[List[MultiStepTransOrderDetailRequest]] = None
    out_biz_no: Optional[str] = None
    passback_params: Optional[str] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
    total_amount: Optional[str] = None
    total_count: Optional[str] = None
    transfer_scene_name: Optional[str] = None
    transfer_scene_report_infos: Optional[List[TransferSceneReportInfo]] = None
