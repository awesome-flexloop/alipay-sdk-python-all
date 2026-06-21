#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneProductAgreementQueryModel(AlipayModel):
    agreement_sign_type: Optional[str] = None
    alipay_user_id: Optional[str] = None
    channel: Optional[str] = None
    end_effect_time: Optional[str] = None
    item_id: Optional[str] = None
    sign_user_id: Optional[str] = None
    sign_user_type: Optional[str] = None
    start_effect_time: Optional[str] = None
    status: Optional[str] = None
