#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiAffinitycardIdcardnoApplyModel(AlipayModel):
    biz_scene: Optional[str] = None
    id_card_no: Optional[str] = None
    merchant_partner_id: Optional[str] = None
    mobile: Optional[str] = None
    out_biz_no: Optional[str] = None
