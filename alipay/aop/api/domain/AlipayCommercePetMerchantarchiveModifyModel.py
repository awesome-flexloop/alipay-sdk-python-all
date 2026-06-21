#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IndustryPetPictureDTO import IndustryPetPictureDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePetMerchantarchiveModifyModel(AlipayModel):
    archive_id: Optional[str] = None
    external_pet_id: Optional[str] = None
    pet_birthday: Optional[str] = None
    pet_gender: Optional[str] = None
    pet_nick: Optional[str] = None
    pet_no_baby: Optional[str] = None
    pet_pic_list: Optional[List[IndustryPetPictureDTO]] = None
    pet_species: Optional[str] = None
    pet_species_code: Optional[str] = None
    pet_type: Optional[str] = None
