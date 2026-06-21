#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TenantListNftDTO import TenantListNftDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftCtocOperationOnlineModel(AlipayModel):
    id_no: Optional[str] = None
    id_type: Optional[str] = None
    operation: Optional[str] = None
    tenant_nft_list: Optional[List[TenantListNftDTO]] = None
