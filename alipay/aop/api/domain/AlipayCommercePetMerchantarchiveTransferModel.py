#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePetMerchantarchiveTransferModel(AlipayModel):
    archive_id: Optional[str] = None
    external_pet_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    user_id: Optional[str] = None
