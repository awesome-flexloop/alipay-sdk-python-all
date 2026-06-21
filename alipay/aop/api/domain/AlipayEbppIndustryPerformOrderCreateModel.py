#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProfitSharingRequest import ProfitSharingRequest
from alipay.aop.api.domain.TradeAssetRequest import TradeAssetRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryPerformOrderCreateModel(AlipayModel):
    alipay_trade_asset: Optional[TradeAssetRequest] = None
    bill_amount: Optional[str] = None
    create_type: Optional[str] = None
    inst_smid: Optional[str] = None
    open_id: Optional[str] = None
    out_no: Optional[str] = None
    profit_sharing_list: Optional[List[ProfitSharingRequest]] = None
    service_account: Optional[str] = None
    timeout_close: Optional[str] = None
    unique_code: Optional[str] = None
    user_id: Optional[str] = None
