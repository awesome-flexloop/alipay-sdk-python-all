#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Participant import Participant
from alipay.aop.api.domain.TransOrderDetail import TransOrderDetail
from alipay.aop.api.domain.TransferSceneReportInfo import TransferSceneReportInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundBatchUniTransferModel(AlipayModel):
    biz_scene: Optional[str] = None
    business_params: Optional[str] = None
    order_title: Optional[str] = None
    original_order_id: Optional[str] = None
    out_batch_no: Optional[str] = None
    payer_info: Optional[Participant] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
    total_count: Optional[str] = None
    total_trans_amount: Optional[str] = None
    trans_order_list: Optional[List[TransOrderDetail]] = None
    transfer_scene_name: Optional[str] = None
    transfer_scene_report_infos: Optional[TransferSceneReportInfo] = None
