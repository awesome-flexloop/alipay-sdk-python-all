#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FxiaokeCreateOrUpdateCustomerCloudPlatformRequest import FxiaokeCreateOrUpdateCustomerCloudPlatformRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalCloudplatformModifyModel(AlipayModel):
    create_or_update_customer_cloud_platform_request: Optional[FxiaokeCreateOrUpdateCustomerCloudPlatformRequest] = None
