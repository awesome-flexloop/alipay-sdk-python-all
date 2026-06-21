#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryProjectArtifactDTO import DeliveryProjectArtifactDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArtifactNameDTO(AlipayModel):
    other: Optional[List[DeliveryProjectArtifactDTO]] = None
    standard: Optional[List[DeliveryProjectArtifactDTO]] = None
