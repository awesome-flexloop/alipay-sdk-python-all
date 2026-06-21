#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.WelfareEcoStoreInfo import WelfareEcoStoreInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoWelfareCodeSyncModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    code: Optional[str] = None
    code_expire_date: Optional[str] = None
    code_num: Optional[str] = None
    code_pic_url: Optional[str] = None
    code_start_date: Optional[str] = None
    code_status: Optional[str] = None
    code_status_date: Optional[str] = None
    code_type: Optional[str] = None
    extend_params: Optional[str] = None
    isv_code: Optional[str] = None
    store_info: Optional[WelfareEcoStoreInfo] = None
    sync_date: Optional[str] = None
    welfare_user_id: Optional[str] = None
