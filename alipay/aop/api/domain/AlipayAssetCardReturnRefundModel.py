#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RechargeDetail import RechargeDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetCardReturnRefundModel(AlipayModel):
    asset_id: Optional[str] = None
    asset_id_type: Optional[str] = None
    biz_dt: Optional[str] = None
    biz_from: Optional[str] = None
    extend_info: Optional[str] = None
    fund_scence: Optional[str] = None
    is_cancel: Optional[str] = None
    open_id: Optional[str] = None
    operator: Optional[str] = None
    out_biz_no: Optional[str] = None
    recharge_details: Optional[List[RechargeDetail]] = None
    return_amount: Optional[str] = None
    return_asset_amount: Optional[str] = None
    return_fee_amount: Optional[str] = None
    return_fee_asset_amount: Optional[str] = None
    user_id: Optional[str] = None
