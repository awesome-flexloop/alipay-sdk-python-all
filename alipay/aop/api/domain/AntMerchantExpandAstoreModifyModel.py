#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SettleInfoModel import SettleInfoModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAstoreModifyModel(AlipayModel):
    a_store_id: Optional[str] = None
    mobile: Optional[str] = None
    settle_infos: Optional[SettleInfoModel] = None
