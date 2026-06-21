#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetPointVoucherprodAssetbillQueryModel(AlipayModel):
    asset_id: Optional[str] = None
    asset_type: Optional[str] = None
    biz_no: Optional[str] = None
    biz_type: Optional[str] = None
    end_biz_dt: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    start_biz_dt: Optional[str] = None
    user_id: Optional[str] = None
