#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsCompany import InsCompany
from alipay.aop.api.domain.InsPartnerOrganization import InsPartnerOrganization
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEmploymentProductOrderModel(AlipayModel):
    channel: Optional[str] = None
    merchant: Optional[InsCompany] = None
    out_biz_no: Optional[str] = None
    partner_organization: Optional[InsPartnerOrganization] = None
    recom_flow_no_list: Optional[str] = None
    scene_code: Optional[str] = None
