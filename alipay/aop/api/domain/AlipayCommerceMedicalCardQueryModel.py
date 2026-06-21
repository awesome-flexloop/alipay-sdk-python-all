#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalCardQueryModel(AlipayModel):
    auth_code: Optional[str] = None
    buyer_id: Optional[str] = None
    card_org_no: Optional[str] = None
    extend_params: Optional[str] = None
    ins_type: Optional[str] = None
    open_id: Optional[str] = None
    return_url: Optional[str] = None
    scene: Optional[str] = None
    version_no: Optional[str] = None
