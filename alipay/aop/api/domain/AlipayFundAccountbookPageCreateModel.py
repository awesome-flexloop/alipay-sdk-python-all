#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusinessParamDTO import BusinessParamDTO
from alipay.aop.api.domain.PrincipalInfoDTO import PrincipalInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAccountbookPageCreateModel(AlipayModel):
    account_book_alias: Optional[str] = None
    biz_scene: Optional[str] = None
    business_param: Optional[BusinessParamDTO] = None
    out_biz_no: Optional[str] = None
    principal_info: Optional[PrincipalInfoDTO] = None
    product_code: Optional[str] = None
