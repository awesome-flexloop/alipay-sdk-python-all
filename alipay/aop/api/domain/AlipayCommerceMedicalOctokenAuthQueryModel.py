#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOctokenAuthQueryModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    call_url: Optional[str] = None
    ch_info: Optional[str] = None
    extend_params: Optional[str] = None
    ol_biz_type_code: Optional[str] = None
    open_id: Optional[str] = None
    org_cfc_id: Optional[str] = None
    org_chnl_crtf_code: Optional[str] = None
    partner_city_code: Optional[str] = None
    partner_id: Optional[str] = None
    req_biz_no: Optional[str] = None
    total_amount: Optional[str] = None
