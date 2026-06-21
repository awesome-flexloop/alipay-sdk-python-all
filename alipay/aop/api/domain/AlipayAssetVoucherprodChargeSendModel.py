#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VcpAssetDetail import VcpAssetDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetVoucherprodChargeSendModel(AlipayModel):
    amount: Optional[str] = None
    asset_amount: Optional[str] = None
    asset_details: Optional[List[VcpAssetDetail]] = None
    asset_id: Optional[str] = None
    asset_id_type: Optional[str] = None
    asset_type: Optional[str] = None
    biz_dt: Optional[str] = None
    extend_info: Optional[str] = None
    fund_scence: Optional[str] = None
    out_biz_no: Optional[str] = None
    publisher_open_id: Optional[str] = None
    publisher_user_id: Optional[str] = None
