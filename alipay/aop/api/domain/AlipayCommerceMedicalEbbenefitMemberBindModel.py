#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalEbbenefitMemberBindModel(AlipayModel):
    binding_hdf_service: Optional[str] = None
    eb_user_id: Optional[str] = None
    member_id: Optional[str] = None
    out_member_id: Optional[str] = None
    out_user_id: Optional[str] = None
