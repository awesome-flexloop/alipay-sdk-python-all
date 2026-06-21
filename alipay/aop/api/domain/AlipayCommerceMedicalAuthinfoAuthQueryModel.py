#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AuthExtendParams import AuthExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalAuthinfoAuthQueryModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    call_url: Optional[str] = None
    extend_params: Optional[AuthExtendParams] = None
    ins_code: Optional[str] = None
    ol_biz_type_code: Optional[str] = None
    online_drug_chnl_app_id: Optional[str] = None
    open_id: Optional[str] = None
    org_app_id: Optional[str] = None
    org_chnl_crtf_code: Optional[str] = None
    org_code: Optional[str] = None
    req_biz_no: Optional[str] = None
