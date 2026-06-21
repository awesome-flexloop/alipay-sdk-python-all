#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvolvedEntity import InvolvedEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditCreditriskConsultQueryModel(AlipayModel):
    associate_entitys: Optional[List[InvolvedEntity]] = None
    ext_par: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    open_id: Optional[str] = None
    out_distinguish_id: Optional[str] = None
    out_uni_code: Optional[str] = None
    pd_code: Optional[str] = None
    scen: Optional[str] = None
    site: Optional[str] = None
    site_login_id: Optional[str] = None
    site_user_id: Optional[str] = None
