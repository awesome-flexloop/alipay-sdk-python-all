#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZmCarOwnerEvaluateInfo import ZmCarOwnerEvaluateInfo
from alipay.aop.api.domain.ZmCarOwnerOrderInfo import ZmCarOwnerOrderInfo
from alipay.aop.api.domain.ZmCardPictureInfo import ZmCardPictureInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerZmcardProfessionalAddModel(AlipayModel):
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    certification_list: Optional[List[ZmCardPictureInfo]] = None
    conn_key: Optional[str] = None
    evaluate_info: Optional[ZmCarOwnerEvaluateInfo] = None
    open_id: Optional[str] = None
    order_info: Optional[ZmCarOwnerOrderInfo] = None
    picture_list: Optional[List[ZmCardPictureInfo]] = None
    role_type: Optional[str] = None
    specialties: Optional[str] = None
    user_id: Optional[str] = None
    working_years_in_field: Optional[str] = None
