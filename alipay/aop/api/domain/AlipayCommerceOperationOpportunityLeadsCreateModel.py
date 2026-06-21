#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BizEntityInfo import BizEntityInfo
from alipay.aop.api.domain.BsCashierInfo import BsCashierInfo
from alipay.aop.api.domain.BsCertificateInfo import BsCertificateInfo
from alipay.aop.api.domain.BsContactPersonInfo import BsContactPersonInfo
from alipay.aop.api.domain.BsExtraCredentials import BsExtraCredentials
from alipay.aop.api.domain.BsMccInfo import BsMccInfo
from alipay.aop.api.domain.BsShopInfoDetail import BsShopInfoDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationOpportunityLeadsCreateModel(AlipayModel):
    biz_entity_info: Optional[BizEntityInfo] = None
    cashier_info: Optional[List[BsCashierInfo]] = None
    certificate_info: Optional[BsCertificateInfo] = None
    contact_person_info: Optional[BsContactPersonInfo] = None
    custom_pricing: Optional[str] = None
    device_num: Optional[str] = None
    device_type: Optional[str] = None
    extra_credentials: Optional[BsExtraCredentials] = None
    leads_from: Optional[str] = None
    mcc_info: Optional[BsMccInfo] = None
    opportunity_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    shop_info: Optional[BsShopInfoDetail] = None
    source: Optional[str] = None
