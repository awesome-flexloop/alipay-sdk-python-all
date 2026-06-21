#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvolvedEntity import InvolvedEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyApplyCreateModel(AlipayModel):
    alipay_id: Optional[str] = None
    apply_lmt: Optional[str] = None
    associate_entitys: Optional[List[InvolvedEntity]] = None
    biz_no: Optional[str] = None
    biz_scene_no: Optional[str] = None
    biz_tag: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    email: Optional[str] = None
    ext_par: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    login_id: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    op_pd_code: Optional[str] = None
    out_mem_id: Optional[str] = None
    out_uni_code: Optional[str] = None
    request_id: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
