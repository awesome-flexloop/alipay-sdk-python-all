#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BankRepayData import BankRepayData
from alipay.aop.api.domain.HighwaySceneData import HighwaySceneData
from alipay.aop.api.domain.VehicleSettleInfo import VehicleSettleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportVehicleownerSettlementApplyModel(AlipayModel):
    alipay_store_id: Optional[str] = None
    bank_repay_data: Optional[BankRepayData] = None
    biz_agreement_no: Optional[str] = None
    biz_scene_code: Optional[str] = None
    business_params: Optional[str] = None
    card_no: Optional[str] = None
    device_no: Optional[str] = None
    disable_pay_channels: Optional[str] = None
    discountable_amount: Optional[str] = None
    extend_params: Optional[str] = None
    highway_data: Optional[HighwaySceneData] = None
    operator_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    seller_id: Optional[str] = None
    settle_info: Optional[VehicleSettleInfo] = None
    store_id: Optional[str] = None
    subject: Optional[str] = None
    terminal_id: Optional[str] = None
    timeout_express: Optional[str] = None
    total_amount: Optional[str] = None
    undiscountable_amount: Optional[str] = None
