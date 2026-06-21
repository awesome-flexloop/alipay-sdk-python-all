#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MaterialQueryAttachmentDTO import MaterialQueryAttachmentDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalMaterialSyncModel(AlipayModel):
    attachment_name: Optional[str] = None
    attachments: Optional[List[MaterialQueryAttachmentDTO]] = None
    certification_unit: Optional[str] = None
    display_name: Optional[str] = None
    material_no: Optional[str] = None
    material_type: Optional[str] = None
    remark: Optional[str] = None
    valid_until: Optional[str] = None
