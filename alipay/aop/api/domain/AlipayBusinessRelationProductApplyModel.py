#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusinessRelationApplyTargetInfo import BusinessRelationApplyTargetInfo
from alipay.aop.api.domain.BusinessRelationAttachmentInfo import BusinessRelationAttachmentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessRelationProductApplyModel(AlipayModel):
    apply_target_info: Optional[BusinessRelationApplyTargetInfo] = None
    attachment_info: Optional[BusinessRelationAttachmentInfo] = None
    biz_no: Optional[str] = None
    group_id: Optional[str] = None
    group_sub_type: Optional[str] = None
    group_type: Optional[str] = None
    operation_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
