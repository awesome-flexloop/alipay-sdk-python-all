#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttachmentInfo import AttachmentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectAttachmentUploadModel(AlipayModel):
    attachment_info: Optional[List[AttachmentInfo]] = None
    memo: Optional[str] = None
    sub_merchant_id: Optional[str] = None
